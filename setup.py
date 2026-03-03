from setuptools import setup, find_packages

setup(
    name="sca-test-repo",
    version="0.1.0",
    description="SCA test repository for software package flow testing",
    packages=find_packages(),
    python_requires=">=3.6",
    install_requires=[
        "tensorflow",
        "nltk",
        "torch",
        "numpy",
        "scikit-learn",
        "pattern",
        "scipy",
        "tensorboardx",
        "spacy",
    ],
)
