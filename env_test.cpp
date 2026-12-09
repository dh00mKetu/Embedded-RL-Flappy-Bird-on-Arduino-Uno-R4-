#include <iostream>
#include "flappy_env.h"

int main(){
    flappyEnv env{};
    State returned_state{env.reset()};
    std::cout<<"bird row: "<<static_cast<int>(returned_state.bird_row)<<'\n';
    std::cout<<" hole tag: "<<static_cast<int>(returned_state.hole_tag)<<'\n';
    std::cout<<"wall distance: "<<static_cast<int>(returned_state.wall_distance)<<'\n';
    
    
    for(int i{1};i<=4;++i){
        State returned_val=env.step(1);
        std::cout<<"bird row: "<<static_cast<int>(returned_val.bird_row)<<'\n';
        std::cout<<" hole tag: "<<static_cast<int>(returned_val.hole_tag)<<'\n';
        std::cout<<"wall distance: "<<static_cast<int>(returned_val.wall_distance)<<'\n';
        std::cout<<"Game over: "<<env.Game_Over()<<'\n';
    }

    returned_state=env.reset();
    for(int i{1};i<=6;++i){
        int action{i%2};
        State returned_val=env.step(action);
        std::cout<<"bird row: "<<static_cast<int>(returned_val.bird_row)<<'\n';
        std::cout<<" hole tag: "<<static_cast<int>(returned_val.hole_tag)<<'\n';
        std::cout<<"wall distance: "<<static_cast<int>(returned_val.wall_distance)<<'\n';
        std::cout<<"Game over: "<<env.Game_Over()<<'\n';
    }
    returned_state=env.reset();
    for(int i{1};i<=6;++i){
        int action{0};
        State returned_val=env.step(action);
        std::cout<<"bird row: "<<static_cast<int>(returned_val.bird_row)<<'\n';
        std::cout<<" hole tag: "<<static_cast<int>(returned_val.hole_tag)<<'\n';
        std::cout<<"wall distance: "<<static_cast<int>(returned_val.wall_distance)<<'\n';
        std::cout<<"Game over: "<<env.Game_Over()<<'\n';
    }

    for(int i{1};i<=20;++i){
        State new_state{env.reset()};
        std::cout<<static_cast<int>(new_state.hole_tag)<<'\n';
    }
    
    
    
    
    return 0;
}