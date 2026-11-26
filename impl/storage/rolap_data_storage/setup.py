# pylint: disable=missing-module-docstring
from setuptools import find_packages
from setuptools import setup

setup(
    name='rolap_data_storage',
    description='''
    Package implementing data storage.
    ''',
    version='1.1.0',
    author='Adam Grzelak, Cezary Maszczyk',
    author_email='cezary.maszczyk@emag.lukasiewicz.gov.pl',
    packages=find_packages(),
    install_requires=[
        'pandas==2.0.3; python_version < "3.12"',
        'pandas==2.2.3; python_version >= "3.12"',
        'psycopg==3.2.4',
        'psycopg-binary==3.2.4',
        'pyarrow==19.0.1',
        'pydantic==2.10.6',
        's3fs==2025.2.0',
        'SQLAlchemy==2.0.38',
    ],
)
