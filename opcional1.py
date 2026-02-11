import pybullet as p
import pybullet_data
import time

physicsClient = p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)

planeId = p.loadURDF("plane.urdf")

startPosition = [0, 0, 1]
euler_angels = [0, 0, 0]
startOrientation = p.getQuaternionFromEuler(euler_angels)

robotId = p.loadURDF("opcional1.urdf", startPosition, startOrientation)
numJoints = p.getNumJoints(robotId)

bodyAngleId = p.addUserDebugParameter("Body", -5, 5 ,0)
armAngleId = p.addUserDebugParameter("Arm", -5, 5, 0)


while(1):
  bodyAngle = p.readUserDebugParameter(bodyAngleId)
  armAngle = p.readUserDebugParameter(armAngleId)

  p.setJointMotorControl2(robotId, 0, p.POSITION_CONTROL, bodyAngle)
  p.setJointMotorControl2(robotId, 1, p.POSITION_CONTROL, armAngle)

  p.stepSimulation()
  time.sleep(1./240.)

p.disconnect()