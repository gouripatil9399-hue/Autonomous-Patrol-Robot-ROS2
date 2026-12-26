from setuptools import setup,find_package
from glob import glob
import os
package_name='patrol_robot'
setup(
  name=package_name,
  version='0.0.1',
  package=find_packages(exclude=['test']),
  data_files=[
    ('share/ament_index/resources_index/package',
     ['resoure/'+package_name]),
    ('share/'+package_name,['package.xml'),
    (os.path.join('share', package_name,'launch'),
     glob('launch/*.launch.py')),
    (os.path.join('share', package_name,'config'),
     glob('config/*.yaml)),
  ],
  install_requires=['setuptools'],
  zip_safe=Ture,
  maintainer='Robot Developer',
  maintainer_email='gouripatil9399@gmail.com',
  discription='Autonomous Patrol Robot using RSO 2 Jazzy',
  lincense='Apache-2.0',
  entry_point={
    'console_scripts':[
      'patrol_nade = partol_robot.patrol_node:main',
    ],
  },
         )
