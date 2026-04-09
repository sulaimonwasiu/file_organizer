from setuptools import setup, find_packages

setup(
    name="file-organizer",
    version="0.1.0",
    author="File Organizer Team",
    author_email="support@file-organizer.com",
    description="Intelligent AI-powered file organization system with web dashboard",
    long_description=open("file_organizer/README.md").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/your-repo/file-organizer",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: End Users/Desktop",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.8",
    install_requires=[
        "typer>=0.9.0",
        "watchdog>=3.0.0",
        "sentence-transformers>=2.2.0",
        "PyPDF2>=3.0.0",
        "fastapi>=0.100.0",
        "uvicorn[standard]>=0.23.0",
        "python-multipart>=0.0.6",
        "jinja2>=3.1.0",
    ],
    entry_points={
        "console_scripts": [
            "organizer=file_organizer.cli:app"
        ],
    },
    include_package_data=True,
    zip_safe=False,
)