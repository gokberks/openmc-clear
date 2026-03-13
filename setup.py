from setuptools import setup

with open("README.md", encoding="utf-8") as f:
    long_description = f.read()

setup(
    name="openmc-clear",
    version="1.0.0",
    description="CLI tool to delete OpenMC-generated output files",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="gokberk",
    url="https://github.com/gokberk/openmc-clear",
    py_modules=["openmc_clear"],
    python_requires=">=3.8",
    entry_points={
        "console_scripts": [
            "openmc-clear=openmc_clear:main",
        ],
    },
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Topic :: Scientific/Engineering :: Physics",
    ],
)
