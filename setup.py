from setuptools import setup, find_packages
from NLPNetSecurityCLI.__version__ import __version__

setup(
    name='NLPNetSecurityCLI',
    version=__version__,
    packages=find_packages(),
    install_requires=[
        'rich',
        'requests'
    ],
    entry_points={
        'console_scripts': [
            'NLPNetSecurityCLI=NLPNetSecurityCLI.main:main',
        ],
    },
    author='Your Name',
    description='LLM-Powered Network Security Assistant',
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    classifiers=[
        "Programming Language :: Python :: 3",
        "Environment :: Console",
        "Intended Audience :: Information Technology",
        "Topic :: Security",
    ],
    python_requires='>=3.8',
)
