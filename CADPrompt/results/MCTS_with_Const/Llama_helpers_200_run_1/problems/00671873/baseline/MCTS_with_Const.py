import cadquery as cq; 
base_length = 0.75; base_width = 0.658737; base_height = 0.284211; 
top_length = 0.347368; top_width = 0.658737; top_height = 0.135789; 
result = (cq.Workplane("XY") 
          .rect(base_length, base_width) 
          .extrude(base_height) 
          .faces("<Z") 
          .rect(top_length, top_width) 
          .extrude(top_height)); 
result.val().exportStl("MCTS_with_Const.stl")