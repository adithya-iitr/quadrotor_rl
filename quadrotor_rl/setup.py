from setuptools import setup, find_packages

package_name = 'quadrotor_rl'

setup(
    name=package_name,
    version='0.1.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=[
        'setuptools',
        'stable-baselines3>=2.0.0',
        'gymnasium>=0.29.0',
        'numpy>=1.21.0',
        'opencv-python',
        'pyyaml',
        'torch',
    ],
    zip_safe=True,
    maintainer='acer',
    maintainer_email='acer@todo.todo',
    description='RL-based path planning for quadrotor with PX4+Gazebo+ROS2',
    license='MIT',
    entry_points={
        'console_scripts': [
            'train    = quadrotor_rl.train:main',
            'evaluate = quadrotor_rl.evaluate:run_evaluation',
        ],
    },
)
