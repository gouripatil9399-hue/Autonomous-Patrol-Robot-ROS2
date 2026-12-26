import rclpy
from rclpy.node import Node

class PatrolRobot(Node):
    def __init__(self):
        super().__init__('patrol_robot')
        self.get_logger().info('Patrol Robot Started')

def main(args=None):
    rclpy.init(args=args)
    node = PatrolRobot()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
