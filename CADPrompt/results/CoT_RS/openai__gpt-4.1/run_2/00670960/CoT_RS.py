import cadquery as cq
import math

# Plate parameters
rect_length = 0.75         # X direction (longer)
rect_width = 0.605769      # Y direction (shorter)
plate_thickness = 0.018035

# Trapezium parameters
trap_base = 0.375          # base length (attached to rectangle)
trap_side = 0.028846       # length of the angled sides
trap_base_angle = 45       # degrees

# Calculate the top length of the trapezium
# The base angle is at the bottom corners
# Each side rises at 45 degrees: deltaX = trap_side * cos(45), deltaY = trap_side * sin(45)
delta = trap_side * math.cos(math.radians(trap_base_angle))
deltaY = trap_side * math.sin(math.radians(trap_base_angle))

top_length = trap_base - 2*delta
trap_height = deltaY

# The base of the trapezium will be attached to the shorter (Y) edge of the rectangle
# Let's place the rectangle centered at (0,0), XY plane, so its edges go from
# X: -rect_length/2 to +rect_length/2
# Y: -rect_width/2 to +rect_width/2

# Let's shift the trapezium slightly to the right of center:
trap_offset_x = 0.05  # positive X shift
trap_base_y = rect_width/2          # attach to top edge of rectangle
trap_base_x_center = trap_offset_x  # center of base on X axis

# Points of trapezium (starting from left base corner, CCW):
# Left base point
p0 = (trap_base_x_center - trap_base/2, trap_base_y)
# Right base point
p1 = (trap_base_x_center + trap_base/2, trap_base_y)
# Right top point
p2 = (p1[0] - delta, p1[1] + deltaY)
# Left top point
p3 = (p0[0] + delta, p0[1] + deltaY)

# Start building the model
result = (
    cq.Workplane('XY')
    # Draw the plate
    .rect(rect_length, rect_width)
    # Draw the trapezium
    .polyline([p0, p1, p2, p3, p0])
    .close()
    .extrude(plate_thickness)
)

# Export
result.val().exportStl("CoT_RS.stl")