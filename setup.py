#!/usr/bin/env python

from setuptools import setup

setup(name='packager',
      version='1.0',
      description='CVRA code dependencies handling tool',
      author='Antoine Albertelli',
      author_email='a.albertelli@cvra.ch',
      url='https://github.com/cvra/packager',
      license='BSD',
      install_requires=['PyYAML', 'Jinja2'],
      scripts=['packager.py'],
      )
