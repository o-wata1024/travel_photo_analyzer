# Copyright (c) 2026 owtr
# SPDX-License-Identifier: MIT

from setuptools import find_packages, setup

package_name = 'travel_photo_analyzer'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='owtr',
    maintainer_email='xtend329@gmail.com',
    description='A ROS 2 package for analyzing travel photo categories',
    license='MIT',
    extras_require={
        'test': [
            'pytest',
        ],
    },

    entry_points={
        'console_scripts': [
            'photo_input = travel_photo_analyzer.photo_input_node:main',
            'photo_analysis = travel_photo_analyzer.photo_analysis_node:main',
        ],
    },
)
