import gym
from gym import spaces
from stable_baselines3 import PPO
import numpy as np
import serial

class MotorEnv(gym.Env):
  def __init__(self):
    self.action_space = spaces.Discrete(3) # 0: low, 1: medium, 2: high speed
    self.observation_space = spaces.Box(low=0, high=100, shape=(2,), dtype=np.float32) # Current, vibration
    self.ser = serial.Serial('/dev/ttyACM0', 9600)

  def step(self, action):
    self.ser.write(str(action).encode())
    data = self.ser.readline().decode().strip().split(',')
    current, vibration = float(data[0]), float(data[1])
    state = np.array([current, vibration])
    reward = -current + (100 - vibration) / 100 # Minimize current, maximize stability
    done = False
    return state, reward, done, {}

  def reset(self):
    return np.array([0.0, 0.0])

env = MotorEnv()
model = PPO("MlpPolicy", env, verbose=1)
model.learn(total_timesteps=10000)
model.save("rl_motor_model")
