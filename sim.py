import numpy as np
class flappyEnv:
    def __init__(self):
        self.play_zone_row=8
        self.play_zone_col=12
        self.movement_to_left=1
        self.bird_size=1
        self.velocity_down=1
        self.gap_consecutive_walls=5
        self.hole_size=3
        self.bird_col=2
        self.rng=np.random.default_rng()


    def reset(self):
        self.bird_row=3
        self.wall_col=11
        self.hole_tag=self.rng.integers(0,6)
        return (self.bird_row, self.hole_tag, (self.wall_col - self.bird_column))


    def step(self,action):
        if (action == 1):
            self.bird_row-=1
        if (action == 0):
            self.bird_row+=1
        if (self.bird_row<0):
            self.bird_row=0
        if (self.bird_row>7):
            self.bird_row=7
        self.wall_col-=1
        if (self.wall_col<0):
            self.wall_col=11
            self.hole_tag = self.rng.integers(0, 6)
        done = False
        if (self.bird_column==self.wall_col):
            if (self.hole_tag<=self.bird_row<(self.hole_tag+self.hole_size)):
                done = False
            else:
                done = True
        if (done):
            Reward= -1
        else:
            Reward= 1
        return ((self.bird_row, self.hole_tag, (self.wall_col - self.bird_column)),Reward,done)