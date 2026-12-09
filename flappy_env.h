#pragma once
#include <stdint.h>
#include <stdexcept>

struct State{
    uint8_t bird_row{};
    uint8_t hole_tag{};
    uint8_t wall_distance{};
};

class flappyEnv{
public:
    const uint8_t matrix_size_row{8};
    const uint8_t matrix_size_col{12};
    const uint8_t first_row_index{0};
    const uint8_t last_row_index{7};
    const uint8_t first_col_index{0};
    const uint8_t last_col_index{11};
    const uint8_t distance_from_wall_to_next{6};
    const uint8_t hole_size{3};
    const uint8_t bird_col{2};

    bool Game_Over()const{
        return GameOver;
    }


    State step(int action){
        if (GameOver){
            throw std::invalid_argument("Game Over!!");
        }

        if (action==0){
            bird_row+=1;
        }
        else if (action==1){
            bird_row-=1;
        }
        else{
            throw std::invalid_argument("Invalid Action");
        }
        wall_col-=1;
        if (bird_row<0){
            bird_row=static_cast<int8_t>(first_row_index);
        }
        if (bird_row>7){
            bird_row=static_cast<int8_t>(last_row_index);
        }

        if (bird_col==wall_col){
            if (hole_tag<=bird_row && bird_row<(hole_tag+hole_size)){
                    wall_col=bird_col+distance_from_wall_to_next;
                    hole_tag=generate_hole();}
            else{
                GameOver = true;
                }}

        uint8_t wall_distance{(static_cast<uint8_t>(wall_col-bird_col))};
        return{static_cast<uint8_t>(bird_row),hole_tag,wall_distance};
    }
    
private:
    int8_t bird_row{};
    uint8_t wall_col{};
    uint8_t hole_tag{generate_hole()};
    bool GameOver{};

    uint32_t rng_state{423};

    uint32_t next_random(){
        rng_state^=(rng_state<<13);
        rng_state^=(rng_state>>17);
        rng_state^=(rng_state<<5);
        return rng_state;
    }

    uint8_t generate_hole(){
        uint32_t next_random_state{next_random()};
        uint32_t num_of_hole_positions{static_cast<uint32_t>(matrix_size_row-hole_size+1)};
        uint8_t valid_output_position{static_cast<uint8_t>(next_random_state%num_of_hole_positions)};
        return valid_output_position;
    }



public: 
    State reset(){
        GameOver = false;
        bird_row = 3;
        wall_col=bird_col+distance_from_wall_to_next;
        hole_tag=generate_hole();
        uint8_t wall_distance{(static_cast<uint8_t>(wall_col-bird_col))};
        return {static_cast<uint8_t>(bird_row),hole_tag,wall_distance};
    }
};