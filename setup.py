from setuptools import setup

setup(
    name="aise-practicals",
    version="1.0.0",
    description="AISE Practicals 1-10 CLI viewer and runner",
    packages=["aise_practicals", "aise_practicals_files"],
    package_dir={
        "aise_practicals": "aise_practicals",
        "aise_practicals_files": ".",
    },
    package_data={
        "aise_practicals_files": ["Practical-*/code.py"],
    },
    include_package_data=True,
    entry_points={
        "console_scripts": [
            "aise=aise_practicals.cli:main",
        ],
    },
    python_requires=">=3.8",
)
