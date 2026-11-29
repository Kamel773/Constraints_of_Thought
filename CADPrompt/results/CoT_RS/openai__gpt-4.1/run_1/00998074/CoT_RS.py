import cadquery as cq

# Parameters
d_circle = 0.358436          # Diameter of the thermometer bulb
rect_length = 0.192347       # Length along thermometer axis (vertical)
rect_width = 0.592709        # Width (horizontal)
rect_height = 7 * rect_width # Height of rectangle
bulb_overlap = 0.02193       # How much the rectangle overlaps the circle (bulb)
hole_dia = 0.052367          # Diameter of the hole
hole_offset = 0.048552       # Distance from rectangle top edge to hole center
extrude_depth = 0.029536     # Extrusion depth

# Center positions
rect_center_y = (d_circle/2 - bulb_overlap) + rect_height/2

# Top edge y = rect_center_y + rect_height/2
# Hole center y = top edge - hole_offset
hole_center_y = rect_center_y + rect_height/2 - hole_offset

# Start sketch: make a closed wire profile for extrude
profile = (
    cq.Workplane("XY")
    # Draw the bulb (circle) at origin
    .circle(d_circle / 2)
    # Move up to rectangle's center and draw rectangle
    .center(0, rect_center_y)
    .rect(rect_width, rect_height)
    # Create a wire loop (closed profile)
    .consolidateWires()
)

# Extrude profile to make a solid
thermometer = profile.extrude(extrude_depth)

# Add hole: move to correct height and create through hole
thermometer = (
    thermometer
    .faces(">Z") # Select top face for hole location
    .workplane(centerOption='CenterOfMass')
    .center(0, hole_center_y - (rect_center_y + rect_height/2))
    .hole(hole_dia)
)

# Export to STL
thermometer.val().exportStl("CoT_RS.stl")
