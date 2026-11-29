from cadquery import cq

# Define the dimensions
width = 0.440093
height = 0.143395
depth = 0.143395
inner_width = 0.382387
inner_height = 0.721321
radius = 0.017381
wall_height = 0.131228
x_translation = width / 2 - 0.030417
y_translation = height / 2 - 0.030417 + 0.001564
z_translation = height / 2

# Create the base
base = cq.Workplane('XY').rect(width, height).extrude(depth)

# Create the wall sketch
wall_sketch = (cq.Workplane('XY')
                .rect(width, height)
                .fillet(radius)
                .extrude(0.001)  # Add a small extrusion to create a solid
                )

# Create the inner rectangle sketch
inner_sketch = (cq.Workplane('XY')
                .rect(inner_width, inner_height)
                .translate((width/2 - inner_width/2, height/2 - inner_height/2))
                .extrude(0.001)  # Add a small extrusion to create a solid
                )

# Create the walls
walls = base.faces('top').workplane().placeSketch(wall_sketch).extrude(wall_height)

# Create the hole
hole = base.faces('top').workplane().placeSketch(inner_sketch).extrude(depth)

# Combine the base and walls
open_box = base.union(walls)

# Subtract the hole from the box
open_box = open_box.cut(hole)

# Translate the box to the center
open_box = open_box.translate((x_translation, y_translation, z_translation))

# Save the output as an STL file
open_box.val().exportStl('CoT.stl')