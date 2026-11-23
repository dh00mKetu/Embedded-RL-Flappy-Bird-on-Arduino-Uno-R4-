import numpy as np
class flappyEnv:
    def __init__(self):
#describing the world(all constants at once)
#with each passing tick, the world moves one column to left, and the gravity here naturally pulls the bird down one column,
#also the walls appear after 5 gaps(i.e. at the sixth column after a wall),bird size is 1 pixel, 6 possible permutations of the 3 hole gaps,
#
        self.matrix_size_row=8
        self.first_row_index=0
        self.last_row_index=(self.matrix_size_row-1)
        self.matrix_size_col=12
        self.first_col_index=0
        self.last_col_index=(self.matrix_size_col-1)
        #self.game_move_left_per_tick=1
        #self.bird_size=1
        #self.velocity_down=1
        self.distance_from_wall_to_next=6#walls appear after 6 columns
        self.hole_size=3
        self.bird_col=2
        self.reward_pass_thru_hole=1
        self.reward_survive_tick=0.1
        self.reward_collision=-1
        self.rng=np.random.default_rng()


    def reset(self):
        self.GameOver=False
        self.bird_row=3
        self.wall_col=self.bird_col+self.distance_from_wall_to_next
        self.hole_tag=self.rng.integers(0,self.matrix_size_row-self.hole_size+1)
        return (self.bird_row, self.hole_tag, (self.wall_col - self.bird_col))

    #1. bird moves according to action.
    #2. wall scrolls one column left
    #3. clamp the bird to the first and last row.
    #4. check whether the wall is now in the bird's column and whether the bird fits in the hole.
    #5. choose the reward(pass,crash or survive)
    #6. respawn the next wall at the start column, with a new random hole.
    #7.  building the state to return.
    #8. return(state, reward, done)
    def step(self,action):

        if self.GameOver==True:
             raise RuntimeError("GAME OVER!!")
        if (action == 1):#jump
                self.bird_row-=1
        elif (action == 0):#dont jump
                self.bird_row+=1
        else:
             raise ValueError("Invalid Action!!")
        self.wall_col-=1
        if (self.bird_row<0): #clamps on both ends of the matrix
            self.bird_row=0
        if (self.bird_row>7):
            self.bird_row=7
        self.reward=self.reward_survive_tick
        if (self.bird_col==self.wall_col):
            if (self.hole_tag<=self.bird_row<(self.hole_tag+self.hole_size)):
                    self.reward=self.reward_pass_thru_hole+self.reward_survive_tick
                    self.wall_col=self.bird_col+self.distance_from_wall_to_next
                    self.hole_tag=self.rng.integers(0,self.matrix_size_row-self.hole_size+1)
            else:
                    self.GameOver = True
                    self.reward=self.reward_collision
        
        
        
        state = self.bird_row, self.hole_tag, (self.wall_col - self.bird_col)#self.wall_col - self.bird_col= wall_distance_from bird
        return (state,self.reward,self.GameOver)

env = flappyEnv()
print("Initial:", env.reset())

for i in range(10):
    state, reward, done = env.step(1)
    
    print(
        "Tick:", i + 1,
        "Bird:", env.bird_row,
        "Hole:", env.hole_tag,
        "Wall:", env.wall_col,
        "Reward:", reward,
        "Done:", done)
    if done == True:
        break
#coding the agent's brain
    