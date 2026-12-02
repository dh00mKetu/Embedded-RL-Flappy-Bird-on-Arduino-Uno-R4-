import sim
import numpy as np 
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap

env=sim.flappyEnv()
agent=sim.QlearningAgent()
agent.epsilon=0
agent.q_table=np.load("q_table.npy")


#building the game env visually:
def render_frame(state,old_wall_position,old_wall_hole_tag):
    bird_row,hole_tag,wall_distance=state
    world=np.zeros((env.matrix_size_row,env.matrix_size_col),dtype=np.uint8)
    world[bird_row,env.bird_col]=1
    world[:hole_tag,env.bird_col+wall_distance]=2
    world[hole_tag+env.hole_size:,env.bird_col+wall_distance]=2
    if old_wall_position>=0:
        world[:old_wall_hole_tag,old_wall_position]=2
        world[old_wall_hole_tag+env.hole_size:,old_wall_position]=2
    return(world)

env_reset=env.reset()
game_world=render_frame(env_reset,-1,-1)


cmap=ListedColormap(['black','yellow','green'])
im=plt.imshow(game_world,cmap=cmap,interpolation='nearest',vmin=0,vmax=2)

plt.ion()
current_state=env_reset
old_wall_position=-1
old_wall_hole_tag=-1
score=0
ticks_survived=0
total_reward=0
fig = plt.gcf()
fig_number = fig.number
plt.suptitle("Q-Learning Flappy Bird")
plt.axis("off")
#the game loop
while not env.GameOver and plt.fignum_exists(fig_number):
    action_chosen=agent.choose_action(current_state)
    new_state,reward,done=env.step(action_chosen)
    if reward==1.1:
        old_wall_hole_tag=current_state[1]
        old_wall_position=env.bird_col
        score+=1
    elif 0<=old_wall_position:
        old_wall_position-=1
    current_state=new_state
    new_world=render_frame(current_state,old_wall_position,old_wall_hole_tag)
    total_reward+=reward
    if not done:
        ticks_survived+=1
    im.set_data(new_world)
    plt.title(f"Score: {score} | Ticks: {ticks_survived} | Reward: {total_reward:.1f}")
    plt.pause(0.2)
    
plt.ioff()
plt.show()