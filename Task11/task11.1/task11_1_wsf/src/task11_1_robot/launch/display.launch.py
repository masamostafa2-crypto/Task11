import os
from ament_index_python.packages import get_package_share_directory
import launch
from launch.substitutions import LaunchConfiguration, Command
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
import launch_ros
from launch_ros.parameter_descriptions import ParameterValue 

def generate_launch_description():
    package_name = 'task11_1_robot'
    urdf_relative_path = 'urdf/model.urdf.xacro'
    rviz_relative_path = 'config/config.rviz'
    
    pkgpath = get_package_share_directory(package_name)
    
    urdf_path = os.path.join(pkgpath, urdf_relative_path)
    rviz_path = os.path.join(pkgpath, rviz_relative_path)

    robot_description_content = ParameterValue(
        Command(['xacro ', urdf_path]), value_type=str
    )   
    use_sim_time = LaunchConfiguration('use_sim_time'
                                       )
    
    params = {
        'robot_description': robot_description_content,
        'use_sim_time': use_sim_time
    }
    
    robot_state_publisher_node = launch_ros.actions.Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        output='screen',
        parameters=[params] 
    )
    
    joint_state_publisher_node = launch_ros.actions.Node(
        package='joint_state_publisher',
        executable='joint_state_publisher',
        name='joint_state_publisher',
        output='screen',
        parameters=[{'use_sim_time': use_sim_time}]
    )
    
    rviz_node = launch_ros.actions.Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        output='screen',
        arguments=['-d', rviz_path],
        parameters=[{'use_sim_time': use_sim_time}]
    )
    
    gazebo_pkg = get_package_share_directory('ros_gz_sim')
    gazebo_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(gazebo_pkg, 'launch', 'gz_sim.launch.py')
        ),
        launch_arguments={'gz_args': '-r empty.sdf'}.items()
    )

    spawn_robot_node = launch_ros.actions.Node(
        package='ros_gz_sim',
        executable='create',
        arguments=['-topic', 'robot_description', '-name', 'my_robot', '-z', '0.2'],
        output='screen'
    )

    
    ros_gz_bridge_node = launch_ros.actions.Node(
         package='ros_gz_bridge',
    executable='parameter_bridge',
    arguments=[
        '/joint_states@sensor_msgs/msg/JointState[gz.msgs.Model',
        '/cmd_vel@geometry_msgs/msg/Twist]gz.msgs.Twist',
        '/odom@nav_msgs/msg/Odometry[gz.msgs.Odometry',
    ],
    output='screen'
    )
    
    return launch.LaunchDescription([
        launch.actions.DeclareLaunchArgument(
            name='use_sim_time', 
            default_value='true',
            description='Use simulation (Gazebo) clock if true'
        ),
        robot_state_publisher_node,
        joint_state_publisher_node,
        rviz_node,
        spawn_robot_node,
        gazebo_launch,
        ros_gz_bridge_node
    ])