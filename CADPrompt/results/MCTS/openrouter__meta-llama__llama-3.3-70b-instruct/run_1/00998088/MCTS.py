from cadquery import cq

# Step 1: Create a sketch of a long rectangle with dimensions 1.5 units in length and 0.413793 units in width.
result = cq.Workplane("XY").rect(1.5, 0.413793)

# Step 2: Extrude the sketch of the long rectangle by 0.031034 units in height to create the base of the rectangular 3D object.
result = result.extrude(0.031034)

# Step 3: Create two sketches of small rectangles with calculated dimensions and rounded edges at two corners corresponding to the longer edge of the rectangle, to define the cutouts.
small_rect_length = (1.5 - 1.28276) / 2
small_rect_width = 0.413793 - 0.31034
small_rect = cq.Workplane("XY").rect(small_rect_length, small_rect_width).extrude(0.031034).fillet(0.025) # extrude to create a solid before applying fillet

# Step 4: Negatively extrude the small rectangle sketches to create the symmetrically placed cutouts with rounded edges at two corners of the rectangular plate.
result = result.faces("<Z").fillet(0.01).faces(">Z").workplane().moveTo(-0.75 + small_rect_length/2, 0.1018965).rect(small_rect_length, small_rect_width).cutThruAll().faces("<Z").fillet(0.01).faces(">Z").workplane().moveTo(0.75 - small_rect_length/2 - small_rect_length, 0.1018965).rect(small_rect_length, small_rect_width).cutThruAll()

# Save the output as an STL file
result.val().exportStl("MCTS.stl")