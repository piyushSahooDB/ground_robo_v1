from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import TimerAction
#from launch_ros.actions import 
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
import os

from ament_index_python.packages import get_package_share_directory


def generate_launch_description():
    ld=LaunchDescription()
   
    gz_sim=get_package_share_directory('ros_gz_sim')
    pkg_path=get_package_share_directory('bot_controller')

    mod_path=os.path.join(pkg_path,"model","robo_v3.urdf")


    gz_runner=IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(gz_sim,'launch','gz_sim.launch.py')
        ),
        launch_arguments={
            "gz_args":os.path.join(pkg_path,"worlds","marker_world.sdf")
        }.items()
    )

    bridge_params=os.path.join(
        pkg_path,"params","bridge_params.yaml"
    )

    start_bridge=Node(
        package="ros_gz_bridge",
        executable="parameter_bridge",
        arguments=[
            '--ros-args',
            '-p',
            f'config_file:={bridge_params}',
        ],
        output='screen'
    )





    with open(mod_path,"r") as mod_path_file:
        model=mod_path_file.read()
        mod_path_file.close()
    
    #with open(mod_path2) as mod_path_file_2:
    #    model2=mod_path_file_2.read()
    #    mod_path_file_2.close()



    
    rob_bod_publisher=Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        parameters=[{'robot_description': model,
                     'use_sim_time': True}],
        #output='screen',
    )

    #robo_2_pub=Node(
    #    package="robot_state_publisher",
    #    executable="robot_state_publisher",
    #    parameters=[{'robot_description': model2,
    #                 'use_sim_time': True
#
    #    }]
    #)

    rob_bod=Node(
        package="robot_state_publisher",
        executable="robot_state_publisher",
        parameters=[{"robot_description":model}],
        

    
    )

    square_motion_trial_1=Node(
        package="bot_controller",
        executable="square_motion",
    )

    square_motion_trial_2=Node(
        package="bot_controller",
        executable="square_motion",
    )



    birth=Node(
        package="ros_gz_sim",
        executable="create",
        arguments=["-name","robo_v2","-topic","/robot_description"],
        #arguments={"-name":"robo_v1","-topic":"/robot_description"}.items()

        #arguments=[{"name"}]
    )

    waiter=TimerAction(
        period="60",
        actions=[birth]
    )



    """
    joystick = Node(
    package='turtlesim',
    executable='turtle_teleop_key',
    prefix='bash -c "xterm -e ros2 run turtlesim turtle_teleop_key"',
    output='screen'
    )
    """
    track_motion=Node(
        package="bot_controller",
        executable="track_motion_2",

    )

    gpt_motion=Node(
        package="bot_controller",
        executable="gpt_ref",
    )



    #ld.add_action(joystick)
    ld.add_action(gz_runner)
    ld.add_action(rob_bod_publisher)
    #ld.add_action(robo_2_pub)
    #ld.add_action(rob_bod)
    #ld.add_action(waiter)
    #ld.add_action()
    #ld.add_action(straight_motion)
    #ld.add_action(square_motion_trial_1)
    #ld.add_action(square_motion_trial_2)
    ld.add_action(birth)
    ld.add_action(track_motion)
    #ld.add_action(gpt_motion)

    ld.add_action(start_bridge)
    

    return ld