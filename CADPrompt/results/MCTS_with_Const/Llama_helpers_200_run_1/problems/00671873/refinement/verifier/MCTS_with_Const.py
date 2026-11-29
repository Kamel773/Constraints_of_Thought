import cadquery as cq; 
# Disagree with UNVERIFIED: Base level length, width, height, Second step length, width, height
# Disagree with UNVERIFIED: Height of the second step above the base
base_length = 0.75; base_width = 0.658737; base_height = 0.284211; 
top_length = 0.347368; top_width = 0.658737; top_height = 0.135789; 
result = (cq.Workplane("XY") 
          .rect(base_length, base_width) 
          .extrude(base_height) 
          .faces("<Z") 
          .rect((base_length - (base_length - top_length)) / 2, base_width / 2) 
          .extrude(top_height) 
          .union(cq.Workplane("XY") 
                 .rect(base_length, base_width) 
                 .extrude(base_height)) 
          ); 
result.val().exportStl("MCTS_with_Const.stl")