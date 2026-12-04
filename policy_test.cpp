#include "policy.h"
#include <iostream>
#include <fstream>


int get_packed_action(int bird_row,int hole_tag,int wall_distance){
    const uint8_t packing_order{8};
    uint16_t flat_index{static_cast<uint16_t>((36*bird_row)+(6*hole_tag)+(wall_distance-1))};
    uint8_t byte_index{static_cast<uint8_t>(flat_index/packing_order)};
    uint8_t bit_offset{static_cast<uint8_t>(flat_index%packing_order)};
    uint8_t shift_amount{static_cast<uint8_t>(7-bit_offset)};
    uint8_t byte{(policy[byte_index])};
    uint8_t shifted_byte{static_cast<uint8_t>(byte>>shift_amount)};
    uint8_t expected_action{static_cast<uint8_t>(shifted_byte&1)};
    return expected_action;
}

int main(){
    std::ifstream file("reference_actions.txt");
    int value{};
    
    
    if (!(file.is_open())){
        std::cerr<< "Couldn't open file.\n";
        return 1;
    }
    
    int mismatches{0};
    //int n{1};
    //int count{5};
   

    for (int a {0};a<=7;++a){
        for (int b{0};b<=5;++b){
            for (int c{1};c<=6;++c){
                int cpp_action{get_packed_action(a,b,c)};
                file>>value;
                if (cpp_action != value){
                    mismatches+=1;
                }

            }
        }
        
    }
    std::cout<<mismatches<<'\n';
    return 0;
}