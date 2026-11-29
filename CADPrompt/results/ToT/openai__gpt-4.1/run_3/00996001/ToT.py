# Import CADQuery
import cadquery as cq

# Dimensions
leg_width = 0.416667          # width of the table legs (verticals)
crossbar_width = 0.083333     # width of the horizontal section
total_width = 1.0             # total width of the table
height = 0.475                # extrusion height
hole_diameter = 0.1375        # diameter of the hole

# Calculate positions
leg_offset = (total_width - 2*leg_width - crossbar_width) / 2
bar_y1 = 0
bar_y2 = crossbar_width

# Create the "U" shape as a wire by outlining the profile (counter-clockwise)
sketch = (
    cq.Workplane("XY")
    .moveTo(-total_width/2, 0)  # Start at bottom left of left leg
    .lineTo(-total_width/2, height)  # Up left leg
    .lineTo(-total_width/2 + leg_width, height)  # Right along top of left leg
    .lineTo(-total_width/2 + leg_width, crossbar_width)  # Down to horizontal bar
    .lineTo(total_width/2 - leg_width, crossbar_width)  # Right to start of right leg
    .lineTo(total_width/2 - leg_width, height)  # Up right leg
    .lineTo(total_width/2, height)  # Out to right edge
    .lineTo(total_width/2, 0)       # Down to base of right leg
    .lineTo(total_width/2 - leg_width, 0)  # In along bottom
    .lineTo(total_width/2 - leg_width, crossbar_width)  # Up to horizontal bar
    .lineTo(-total_width/2 + leg_width, crossbar_width) # Left along horizontal
    .lineTo(-total_width/2 + leg_width, 0)  # Down to base of left leg
    .close()
)

# Extrude the sketch upward to form the solid
result = sketch.extrude(height)

# Place the hole at the center of the horizontal crossbar (underside of table)
hole_depth = crossbar_width
hole_z = crossbar_width  # Z coordinate at the crossbar

result = (
    result.faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .hole(hole_diameter)
)

# Export to STL
result.val().exportStl("ToT.stl")