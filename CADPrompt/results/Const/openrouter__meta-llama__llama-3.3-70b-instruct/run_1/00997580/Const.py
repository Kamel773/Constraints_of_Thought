from cadquery import cq

# Step 1: Create a sketch of the larger rectangle for the base object.
base_length = 1.125
base_width = 1.5
base_height = 0.06

# Step 2: Extrude the sketch to form the base object with specified height.
base_obj = (cq.Workplane("XY")
              .rect(base_length, base_width)
              .extrude(base_height)
              )

# Step 3: Create a sketch of the smaller rectangle for the slot on the top face.
slot_length = 0.3825
slot_width = 0.7575
slot_depth = 0.03

# Step 4: Negatively extrude the slot sketch to form the slot with specified depth.
result = (base_obj
           .faces("+Z") # Select the top face
           .workplane() # Create a workplane on the top face
           .rect(slot_length, slot_width) # Create a sketch of the slot
           .cutThruAll() # Negatively extrude the slot
           )

# Export the result as an STL file
result.val().exportStl("Const.stl")