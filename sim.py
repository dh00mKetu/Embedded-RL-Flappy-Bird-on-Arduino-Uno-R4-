import numpy as np
class flappyEnv:#executes action and simulates the game(in agent's mind)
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
        return (state,self.reward,self.GameOver)#this is the next state we receive from the environment


#coding the agent's brain
#the epsilon greedy function
class QlearningAgent:#chooses action and updates the Q table
    def __init__(self):
        self.epsilon=1.00
        self.epsilon_decay=0.997
        self.q_table=np.zeros((8,6,6,2))
        self.alpha= 0.2#learning rate
        self.gamma= 0.9#discount factor
        
    
    def choose_action(self,state):
        random_value=np.random.rand()
        if (random_value<self.epsilon):
            return (np.random.choice([0,1]))
        else:
            bird_row,hole_tag,distance_to_next_wall = state
            return (np.argmax(self.q_table[bird_row,hole_tag,(distance_to_next_wall-1)]))

    def update(self, state, action, reward, next_state, done):
        bird_row,hole_tag,distance_to_next_wall=state
        old_q=self.q_table[bird_row,hole_tag,(distance_to_next_wall-1),action]
        if done ==True:
            max_future_q=0
        else:
            next_bird_row,next_hole_tag,_next_distance_to_next_wall=next_state
            max_future_q= np.max(self.q_table[next_bird_row,next_hole_tag,_next_distance_to_next_wall-1])

        new_q=old_q+self.alpha*(reward+self.gamma*(max_future_q)-old_q)
        self.q_table[bird_row,hole_tag,(distance_to_next_wall-1),action]=new_q

if __name__== "__main__":        
    # the training loop
    env=flappyEnv()
    agent=QlearningAgent()
    performance_tracker=np.empty((1000,3))#empty 2d array to store our performance and update it, it holds our states, actions and q values
    for episode in range(1000):
        total_reward=0
        old_state=env.reset()
        for tick in range (1000):
            action_chosen=agent.choose_action(old_state)
            new_state,reward,done=env.step(action_chosen)
            agent.update(old_state,action_chosen,reward,new_state,done)
            total_reward+=reward
            if (done ==True):
                break
            old_state=new_state
            #Performance Tracking
        performance_tracker[episode]=(tick+1,total_reward,agent.epsilon)
        #epsilon decay after each episode
        agent.epsilon=agent.epsilon*agent.epsilon_decay


    #the evaluation loop for trained agent
    eval_performance_tracker=np.empty((100,3))
    agent.epsilon=0
    for episode in range(100):
        eval_total_reward=0
        eval_old_state=env.reset()
        for tick in range(1000):
            eval_action_chosen=agent.choose_action(eval_old_state)
            eval_new_state,eval_reward,done=env.step(eval_action_chosen)
            eval_total_reward+=eval_reward
            if (done ==True):
                break
            eval_old_state=eval_new_state
            #Performance Tracking
        eval_performance_tracker[episode]=(tick+1,eval_total_reward,agent.epsilon)

    #the evaluation loop for random agent
    rand_eval_performance_tracker=np.empty((100,3))
    agent.epsilon=1
    for episode in range(100):
        rand_eval_total_reward=0
        rand_eval_old_state=env.reset()
        for tick in range(1000):
            rand_eval_action_chosen=agent.choose_action(rand_eval_old_state)
            rand_eval_new_state,rand_eval_reward,done=env.step(rand_eval_action_chosen)
            rand_eval_total_reward+=rand_eval_reward
            if (done ==True):
                break
            rand_eval_old_state=rand_eval_new_state
            #Performance Tracking
        rand_eval_performance_tracker[episode]=(tick+1,rand_eval_total_reward,agent.epsilon)


    np.save("training_data",performance_tracker)
    np.save("evaluation_data",eval_performance_tracker)
    np.save("rand_evaluation_data",rand_eval_performance_tracker)
    np.save("q_table",agent.q_table)
