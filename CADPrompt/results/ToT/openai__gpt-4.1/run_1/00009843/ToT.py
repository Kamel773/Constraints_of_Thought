import cadquery as cq
import math

# Dimensions
length1 = 1.40217  # Part 1 length
width1 = 0.062517  # Part 1 width
height1 = 0.75     # All parts height

length2 = 1.27174  # Part 2 length
width2 = 0.103421  # Part 2 width

base_trap = 1.33696   # Trapezoid base (at bottom)
top_trap = 1.2        # Slightly smaller than base
height_trap = 0.75    # Trapezoid height
angle_trap = 72       # Degrees

# Start with base rectangle
result = (cq.Workplane("XY")
          .rect(length1, width1)
          .extrude(height1))

# Center the second rectangle on top of the first
result = (result.faces(" >Z")
          .workplane(centerOption='CenterOfMass')
          .rect(length2, width2)
          .extrude(height1))

# For the trapezoid: create points for the profile
center_x = 0
center_y = 0

# Trapezoid base and top are centered, so calculate half-widths
half_base = base_trap / 2
half_top = top_trap / 2
trap_points = [
    ( -half_base, -height_trap/2 ),   # Bottom left
    (  half_base, -height_trap/2 ),   # Bottom right
    (  half_top,  height_trap/2 ),    # Top right
    ( -half_top,  height_trap/2 )     # Top left
]

# Place the trapezoid on top of the second rectangle
result = (result.faces(" >Z")
          .workplane(centerOption='CenterOfMass')
          .polyline(trap_points)
          .close()
          .extrude(height1))

# Export as STL
result.val().exportStl("ToT.stl")