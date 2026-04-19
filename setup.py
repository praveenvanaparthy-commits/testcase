from setuptools import setup, find_packages

setup(
    name='testcase_generator',
    version='0.1.0',
    description='A package and API for generating test cases from acceptance criteria',
    author='Your Name',
    packages=find_packages(),
    install_requires=[
        'fastapi',
        'uvicorn',
        # Add other dependencies here
    ],
    python_requires='>=3.8',
)