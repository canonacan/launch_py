import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist


class DaireParam(Node):

    def __init__(self):
        super().__init__('daire_param')

        # Hareket parametreleri
        self.declare_parameter('linear_x', 1.0)
        self.declare_parameter('angular_z', 1.0)

        # Kaplumbağanın hareket komutlarını yayınla
        self.publisher_ = self.create_publisher(
            Twist,
            'turtle1/cmd_vel',
            10
        )

        # 0.1 saniyede bir hareket komutu gönder
        self.timer = self.create_timer(0.1, self.hareket_et)

    def hareket_et(self):
        msg = Twist()

        msg.linear.x = float(
            self.get_parameter('linear_x').value
        )

        msg.angular.z = float(
            self.get_parameter('angular_z').value
        )

        self.publisher_.publish(msg)


def main(args=None):
    rclpy.init(args=args)

    node = DaireParam()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
