from cadquery import cq

# Step 1: Create a sketch of a long rectangle with dimensions 1.5 units in length and 0.413793 units in width.
rect_length = 1.5
rect_width = 0.413793
base_plate = cq.Workplane("XY").rect(rect_length, rect_width)

# Step 2: Extrude the sketch of the long rectangle by 0.031034 units in height to create the base rectangular plate.
height = 0.031034
base_plate = base_plate.extrude(height)

# Step 3: Create two sketches of small rectangles with calculated dimensions and rounded edges at two corners corresponding to the longer edge of the rectangle.
small_rect_length = (rect_length - 1.28276) / 2
small_rect_width = rect_width - 0.31034
fillet_radius = 0.025

# Step 4: Negatively extrude the small rectangle sketches to create symmetrically placed cutouts with rounded edges at two corners of the rectangular plate.
base_plate = (
    base_plate
    .faces("+Z").workplane()
    .center(-small_rect_length / 2, -rect_width / 2 + small_rect_width / 2)
    .moveTo(-small_rect_length / 2, -small_rect_width / 2)
    .rect(small_rect_length, small_rect_width)
    .edges(">(0,1)").fillet(fillet_radius)
    .cutThruAll()
    .faces("+Z").workplane()
    .center(small_rect_length / 2, -rect_width / 2 + small_rect_width / 2)
    .moveTo(-small_rect_length / 2, -small_rect_width / 2)
    .rect(small_rect_length, small_rect_width)
    .edges("<(1,0)").fillet(fillet_radius)
    .cutThruAll()
)

# Save the output as an STL file
base_plate.val().exportStl("MCTS.stl")