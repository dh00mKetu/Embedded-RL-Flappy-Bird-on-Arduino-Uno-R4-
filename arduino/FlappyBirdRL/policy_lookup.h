#pragma once
#include "policy.h"
inline int get_packed_action(int bird_row,int hole_tag,int wall_distance){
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