#include <iostream>
#include "flappy_env.h"
#include "policy_lookup.h"
int main(){
    flappyEnv env{};
   
    

    uint32_t total_ticks_survived{0};
    uint16_t successful_episodes{0};
    uint16_t total_episodes{0};
    for (int j{1};j<=100;++j){
        State next_state{env.reset()};
        uint16_t ticks_survived{0};

        for (int i{1};i<=1000;++i){
            int expected_action{get_packed_action(next_state.bird_row,next_state.hole_tag,next_state.wall_distance)};
            next_state = env.step(expected_action);
            if (env.Game_Over()){
                break;
            }
            ticks_survived+=1;
        }
        if (!(env.Game_Over())){
        successful_episodes+=1;
        }
        total_ticks_survived=total_ticks_survived+ticks_survived;
        total_episodes+=1;
    }
    double average_survival_time{static_cast<double>(total_ticks_survived)/total_episodes};


    std::cout<<"total ticks survived: "<<total_ticks_survived<<'\n';
    std::cout<<"successful episodes: "<<successful_episodes<<'\n';
    std::cout<<"average survival time: "<<average_survival_time<<'\n';

    return 0;
}
