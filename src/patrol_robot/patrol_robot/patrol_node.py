import rclpy
from rclpy.node import Node
from.waypoint_manager import WaypointManager

class PatrolRobot(Node):
    def __init__(self):
        super().__init__('patrol_robot')
        self.manager=WaypointManager()
        self.get_logger().info('Patrol Robot Started')
        self.get_logger().info(
            f'Waypoint:{self.manager.get_waypoint()}'
        )

def main(args=None):
    rclpy.init(args=args)
    node = PatrolNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
