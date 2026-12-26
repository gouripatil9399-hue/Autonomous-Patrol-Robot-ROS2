from setuptools import setup
from glob import glob
import os
package_name='patrol_robot'
setup(
  name=package_name,
  version='0.0.1',
  package=[package_name],
  data_files=[
    ('share/ament_index/resources_index/package',
     ['resoure/'+package_name]),
    ('share/'+package_name,['package.xml'),
    (os.path.join('share', package_name,'launch'),
     glob('launch/*.py')),
    (os.patha.join('share', package_name,'config'),
     glob('config/*.yaml)),
  ],
  install_requires=['setuptools'],
  zip_safe=Ture,
  maintainer='Gouri',
  maintainer_email='gouripatil9399@gmail.com',
  discription='Autonomous Patrol Robot using RSO2 Jazzy',
  lincense='MIT',
  entry_point={
    'console_scripts':[
      'patrol_nade = partol_robot.patrol_node:main',
    ],
  },
         )
