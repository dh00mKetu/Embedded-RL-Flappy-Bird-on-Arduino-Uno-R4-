import numpy as np
import matplotlib.pyplot as plt
training_data=np.load("/home/kartik/Desktop/flappy/training_data.npy")
evaluation_data=np.load("/home/kartik/Desktop/flappy/evaluation_data.npy")
rand_evaluation_data=np.load("/home/kartik/Desktop/flappy/rand_evaluation_data.npy")

#TRAINING STATS FOR AGENT
moving_average_ep_no=np.empty((951,3))
for i in range(951):
    moving_average_ep_no[i]=np.mean(training_data[i:(i+50)],axis=0)

moving_average_epsiode_length=np.arange(50,1001)
raw_epsiode_length=np.arange(1,1001)


#finally plotting graphs
figure,axes=plt.subplots(2,2,figsize=(14,10),layout="constrained")
figure.suptitle("Training Performance Dashboard", fontsize=20, fontweight="bold")

x1=raw_epsiode_length
y1=training_data[:,0]
axes[0,0].plot(x1,y1,color="grey",alpha=0.25,label="Raw episode length")
x2=moving_average_epsiode_length
y2=moving_average_ep_no[:,0]
axes[0,0].plot(x2,y2,color="blue",linewidth=2,label="50-episode moving average")
axes[0,0].set_title("Episode Length During Training")
axes[0,0].set_xlabel("Training Episode")
axes[0,0].set_ylabel("Episode Length(Ticks)")
axes[0,0].legend()
axes[0,0].grid(True,alpha=0.25)

#cumulative reward during training
x1=raw_epsiode_length
y1=training_data[:,1]
axes[0,1].plot(x1,y1,color="grey",alpha=0.25,label="Raw Cumulative reward")
x2=moving_average_epsiode_length
y2=moving_average_ep_no[:,1]
axes[0,1].plot(x2,y2,color="red",linewidth=2,label="50-episode moving average")
axes[0,1].set_title("Cumulative Reward During Training")
axes[0,1].set_xlabel("Training Episode")
axes[0,1].set_ylabel("Cumulative Reward")
axes[0,1].legend()
axes[0,1].grid(True,alpha=0.25)

#epsilon decay
x1=raw_epsiode_length
y1=training_data[:,2]
axes[1,0].plot(x1,y1,color="orange")
axes[1,0].set_title("Epsilon Decay During Training")
axes[1,0].set_xlabel("Training Episode")
axes[1,0].set_ylabel("Epsilon")
axes[1,0].grid(True,alpha=0.25)

#block wise training performance
training_block_slices=np.empty((10,100))
for i in range(10):
    training_block_slices[i,:]=training_data[i*100:(i*100)+100,0]

training_block_averages=np.mean(training_block_slices,axis=1)

x1=np.arange(1,11)
y1=training_block_averages
axes[1,1].bar(x1,y1,color="green")
#axes[1,1].bar_label()
axes[1,1].set_title("Block-wise training performance")
axes[1,1].set_xlabel("100-Episode Block")
axes[1,1].set_xticks(x1)
axes[1,1].set_ylabel("Mean Episode Length(Ticks)")
axes[1,1].grid(True,alpha=0.25)

#EVALUATION STATS FOR TRAINED AGENT
print("Trained Agent Data:")
mean_ep_length_and_reward=evaluation_data[:,:2].mean(axis=0)
print(mean_ep_length_and_reward)
min_ep_length_and_reward=evaluation_data[:,:2].min(axis=0)
print(min_ep_length_and_reward)
max_ep_length_and_reward=evaluation_data[:,:2].max(axis=0)
print(max_ep_length_and_reward)
std_ep_length_and_reward=evaluation_data[:,:2].std(axis=0)
print(std_ep_length_and_reward)
perc_ep_reach_1k_tick=np.mean(evaluation_data[:,0]==1000)*100
print(perc_ep_reach_1k_tick)


print(" ")


#EVALUATION STATS FOR EPSILON=1, RANDOM AGENT
print("Random Agent Data:")
rand_mean_ep_length_and_reward=rand_evaluation_data[:,:2].mean(axis=0)
print(rand_mean_ep_length_and_reward)
rand_min_ep_length_and_reward=rand_evaluation_data[:,:2].min(axis=0)
print(rand_min_ep_length_and_reward)
rand_max_ep_length_and_reward=rand_evaluation_data[:,:2].max(axis=0)
print(rand_max_ep_length_and_reward)
rand_std_ep_length_and_reward=rand_evaluation_data[:,:2].std(axis=0)
print(rand_std_ep_length_and_reward)
rand_perc_ep_reach_1k_tick=np.mean(rand_evaluation_data[:,0]==1000)*100
print(rand_perc_ep_reach_1k_tick)

#COMPARISON B/W TRAINED AND RANDOM AGENTS
figure,axes=plt.subplots(1,3,figsize=(12,4),layout="constrained")
figure.suptitle("Random vs. Q-Learning Agent | Evaluation Performance", fontsize=20, fontweight="bold")

#Mean Episode Length
xx1=np.array(["Trained Agent","Random Agent"])
yy1=np.array([mean_ep_length_and_reward[0],rand_mean_ep_length_and_reward[0]])
colors=["blue","Grey"]
b0=axes[0].bar(xx1,yy1,color=colors,width=0.4)
axes[0].bar_label(b0,padding=3)
axes[0].set_title("Mean Episode Length")
axes[0].set_xlabel("Agent Type")
axes[0].set_xticks(xx1)
axes[0].set_ylabel("Episode Length(Ticks)")
axes[0].grid(True,alpha=0.25,axis='y')

#Mean Cumulative Reward
xx1=np.array(["Trained Agent","Random Agent"])
yy1=np.array([mean_ep_length_and_reward[1],rand_mean_ep_length_and_reward[1]])
colors=["blue","Grey"]
b1=axes[1].bar(xx1,yy1,color=colors,width=0.4)
axes[1].bar_label(b1,padding=3)
axes[1].set_title("Mean Cumulative Reward")
axes[1].set_xlabel("Agent Type")
axes[1].set_xticks(xx1)
axes[1].set_ylabel("Reward")
axes[1].grid(True,alpha=0.25,axis='y')

#Success Rate(%)
xx1=np.array(["Trained Agent","Random Agent"])
yy1=np.array([perc_ep_reach_1k_tick,rand_perc_ep_reach_1k_tick])
colors=["blue","Grey"]
b2=axes[2].bar(xx1,yy1,color=colors,width=0.4)
axes[2].bar_label(b2,padding=3)
axes[2].set_title("Success Rate(%)")
axes[2].set_xlabel("Agent Type")
axes[2].set_xticks(xx1)
axes[2].set_ylabel("Success Rate(%)")
axes[2].grid(True,alpha=0.25,axis='y')




plt.savefig("train_perf_dash.png",dpi=300,bbox_inches="tight")
plt.savefig("train_per_dash.svg",format="svg",bbox_inches="tight")
plt.show()