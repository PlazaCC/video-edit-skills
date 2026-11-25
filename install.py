"""Install the video editing skills locally or package them for Claude.ai."""

from argparse import ArgumentParser
from pathlib import Path
import os
import shutil
from tempfile import TemporaryDirectory, mkdtemp
from zipfile import ZIP_DEFLATED, ZipFile


def skill_files(folder):
    return sorted(path for path in folder.rglob("*") if path.is_file())


def same_contents(source, destination):
    if destination.is_symlink() or not destination.is_dir():
        return False
    source_files = [path.relative_to(source) for path in skill_files(source)]
    installed_files = [path.relative_to(destination) for path in skill_files(destination)]
    return source_files == installed_files and all(
        not (destination / path).is_symlink()
        and (source / path).read_bytes() == (destination / path).read_bytes()
        for path in source_files
    )


def install_skill(source, skills_dir):
    destination = skills_dir / source.name
    if same_contents(source, destination):
        print(f"Já atualizado: {destination}")
        return

    skills_dir.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix=".instalacao-", dir=skills_dir.parent) as staging:
        staged = Path(staging) / source.name
        shutil.copytree(source, staged)
        backup = None
        if destination.exists() or destination.is_symlink():
            backup_root = skills_dir.parent / "skills-backups"
            backup_root.mkdir(exist_ok=True)
            backup = Path(mkdtemp(prefix=f"{source.name}-", dir=backup_root)) / source.name
            destination.rename(backup)
        try:
            staged.rename(destination)
        except OSError:
            if backup is not None:
                backup.rename(destination)
            raise
    print(f"Instalado: {destination}")
    if backup is not None:
        print(f"Versão anterior: {backup}")


def package_skill(source, output):
    output.mkdir(parents=True, exist_ok=True)
    archive_path = output / f"{source.name}.zip"
    with ZipFile(archive_path, "w", compression=ZIP_DEFLATED) as archive:
        for path in skill_files(source):
            archive.write(path, path.relative_to(source.parent).as_posix())
    print(f"Pacote: {archive_path}")


def main():
    parser = ArgumentParser(description=__doc__)
    options = parser.add_mutually_exclusive_group()
    options.add_argument("--target", choices=["both", "antigravity", "claude-code"])
    options.add_argument("--zips", type=Path, metavar="PASTA")
    args = parser.parse_args()

    skills_root = Path(__file__).resolve().parent / "skills"
    skills = sorted(path for path in skills_root.iterdir() if (path / "SKILL.md").is_file())
    if not skills:
        parser.error(f"Nenhuma skill encontrada em {skills_root}")

    if args.zips is not None:
        for skill in skills:
            package_skill(skill, args.zips)
        return

    targets = {
        "antigravity": Path.home() / ".gemini" / "config" / "skills",
        "claude-code": Path(os.getenv("CLAUDE_CONFIG_DIR") or Path.home() / ".claude").expanduser() / "skills",
    }
    try:
        for target, directory in targets.items():
            if args.target in (None, "both", target):
                for skill in skills:
                    install_skill(skill, directory)
    except OSError as err:
        parser.exit(1, f"Falha na instalação: {err}\n")


if __name__ == "__main__":
    main()
