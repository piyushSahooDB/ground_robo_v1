from setuptools import find_packages, setup
import os
from glob import glob

package_name = 'g_robo_controller'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[

        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),

        ('share/' + package_name, ['package.xml']),

        ('share/' + package_name + '/launch', glob('launch/*.launch.py')),

        # URDF / models
        (os.path.join('share', package_name, 'model'),
            glob('model/*')),

        # Meshes
        (os.path.join('share', package_name, 'meshes'),
            glob('meshes/*')),

        # Worlds
        (os.path.join('share', package_name, 'worlds'),
            glob('worlds/*')),

        # Params
        (os.path.join('share', package_name, 'params'),
            glob('params/*.yaml')),

    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='piyush',
    maintainer_email='piyush@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'move=g_robo_controller.move:main',
            'square_motion=g_robo_controller.square_motion:main',
            'square_2=g_robo_controller.square_pid:main',
        ],
    },
)
