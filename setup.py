from setuptools import setup
from glob import glob

package_name = 'super_samozhenova_study_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', glob('launch/*.launch.py')),
        ('share/' + package_name + '/params', glob('params/*.yaml')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Your Name',
    maintainer_email='you@example.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    entry_points={
        'console_scripts': [
            'time_printer = super_samozhenova_study_pkg.time_printer:main',
            'even_number_publisher = super_samozhenova_study_pkg.even_number_publisher:main',
            'overflow_listener = super_samozhenova_study_pkg.overflow_listener:main',
        ],
    },
)
