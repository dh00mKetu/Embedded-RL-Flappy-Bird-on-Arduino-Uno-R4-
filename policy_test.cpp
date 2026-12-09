#include "policy.h"
#include <iostream>
#include <fstream>
#include "policy_lookup.h"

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