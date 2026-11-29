from cadquery import cq

cq = cq

# Create the first cylinder with specified dimensions
width = 0.75
height = 1.0  # default height, can be adjusted as needed
diameter = 0.249945
radius = diameter / 2
cylinder1 = (cq.Workplane("XY")
              .circle(radius).extrude(height))

# Create the second cylinder with the same dimensions as the first
cylinder2 = (cq.Workplane("XY")
              .circle(radius).extrude(height)
              .translate((0, 0, 0.125404)))

# Subtract the second cylinder from the first to form a crescent shape
crescent_shape = cylinder1.cut(cylinder2)

# Translate the resulting crescent shape to center it
translation_y = -0.5 * width
centered_crescent = crescent_shape.translate((0, translation_y, 0))

# Export the final shape as an STL file
centered_crescent.val().exportStl("Const.stl")