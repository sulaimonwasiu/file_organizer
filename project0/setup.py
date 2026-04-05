from setuptools import setup, find_packages

setup(
    name="file-organizer",
    version="0.1",
    packages=find_packages(),
    install_requires=[
        "typer",
        "watchdog",
        "sentence-transformers",
        "PyPDF2"
    ],
    entry_points={
        "console_scripts": [
            "organizer=file_organizer.cli:app"
        ],
    },
)