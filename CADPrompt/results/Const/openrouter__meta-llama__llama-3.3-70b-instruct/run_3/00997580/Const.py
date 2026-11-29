from cadquery import cq

# Step 1: Create a sketch for the larger rectangular base object with specified dimensions.
base_length = 1.125
base_width = 1.5
base_height = 0.06

# Step 2: Extrude the sketch to form the base object.
base_obj = (cq.Workplane("XY")
             .rect(base_length, base_width)
             .extrude(base_height))

# Step 3: Create a sketch for the smaller rectangular slot on the top face of the base object.
slot_length = 0.3825
slot_width = 0.7575
slot_depth = 0.03

# Step 4: Negatively extrude the slot sketch to form the slot within the base object.
slot_obj = (base_obj
            .faces("+Z")  # Select the top face
            .workplane()
            .center(base_length / 2 - slot_length / 2, base_width / 2 - slot_width / 2)
            .rect(slot_length, slot_width)
            .cutBlind(-slot_depth))

# Export the final object as an STL file.
slot_obj.val().exportStl("Const.stl")