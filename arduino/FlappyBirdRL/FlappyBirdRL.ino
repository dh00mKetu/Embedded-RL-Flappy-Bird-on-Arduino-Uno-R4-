#include "flappy_env.h"
#include "policy_lookup.h"
#include "Arduino_LED_Matrix.h"
flappyEnv env{};
ArduinoLEDMatrix matrix{};
uint8_t frame[8][12]={0};
State next_state{};
int old_wall_col{-1};
uint8_t old_hole_tag{0};


void render_state(State state){
  for (int i{0};i<=7;++i){
    for (int j{0};j<=11;++j){
      frame[i][j]=0;
    }
  }
    frame[state.bird_row][env.bird_col]=1;
    int wall_col{env.bird_col + state.wall_distance};
    
    

    for (int i{0};i<=7;++i){
      if (i < state.hole_tag || i>= state.hole_tag+env.hole_size){
        frame[i][wall_col]=1;
      }
      
    }
    if (old_wall_col>=0){
      for (int i{0};i<=7;++i){
        if (i<old_hole_tag || i>=old_hole_tag+env.hole_size){

          frame[i][old_wall_col]=1;}
      }
    }
    matrix.renderBitmap(frame,8,12);
}


void setup() {
  matrix.begin();

  next_state=env.reset();
  render_state(next_state);
}

void loop() {
  if (env.Game_Over()){
    old_wall_col=-1;
    next_state=env.reset();
    render_state(next_state);
    delay(150);
    return;
  }
  int next_action{get_packed_action(next_state.bird_row,next_state.hole_tag,next_state.wall_distance)};
  uint8_t current_hole_tag{next_state.hole_tag};
  next_state=env.step(next_action);
  
  if (old_wall_col>=0){
    old_wall_col-=1;
  }
  if (next_state.wall_distance==env.distance_from_wall_to_next){
    old_wall_col=env.bird_col;
    old_hole_tag=current_hole_tag;
  }

  render_state(next_state);
  delay(150);

}
