import cadquery as cq

# Step 1: Define key dimensions
width_rectangle = 0.477273
height_rectangle = 0.2727275
triangle_base = 0.204545
extrude_depth = 0.75

# The width of the pentagon equals the rectangle's width
width_pentagon = width_rectangle
# To compute the triangle's height: we only have its base length, but not height. 
# Since the triangle is isosceles and centered, let's assume the triangle's height so the apex is above the rectangle.
# To form a pentagon (rectangle+isosceles triangle),
# Let's define triangle_height as a variable (can be set as desired for reasonable shape)
# For this problem, let's use the convention that apex is distinct (triangle is tall enough to be visible)

# Let's choose triangle_height = (triangle_base / width_rectangle) * height_rectangle as a proportion, but it's not specified directly.
# For a proportionate pentagon, a reasonable guess is triangle_height = 0.204545 (triangle_base) * (height_rectangle / width_rectangle)
# Or, we can set triangle_height = height_rectangle * (triangle_base / width_rectangle) == 0.2727275 * (0.204545 / 0.477273)
triangle_height = height_rectangle * (triangle_base / width_rectangle)  # proportional

# Step 2: Construct pentagon profile points (2D)
# Rectangle lower left at ( -width_rectangle/2, 0)
rect_ll = (-width_rectangle/2, 0)
rect_lr = ( width_rectangle/2, 0)
rect_ur = ( width_rectangle/2, height_rectangle)
rect_ul = (-width_rectangle/2, height_rectangle)

# Triangle base is centered on rectangle top edge
t_base_left = (-triangle_base/2, height_rectangle)
t_base_right = (triangle_base/2, height_rectangle)
# Triangle apex is above the rectangle, centered
apex = (0, height_rectangle + triangle_height)

# Step 3: Define pentagon vertices in order (starting from bottom left, CCW)
pentagon_pts = [
    rect_ll,            # bottom left
    rect_lr,            # bottom right
    rect_ur,            # top right (rectangle)
    t_base_right,       # right base of triangle
    apex,               # triangle apex
    t_base_left,        # left base of triangle
    rect_ul,            # top left (rectangle)
]

# Step 4: Build 2D profile
pentagon_wire = cq.Workplane("XY").polyline(pentagon_pts).close()

# Step 5: Extrude to prism
pentagon_prism = pentagon_wire.extrude(extrude_depth)

# Step 6: Export as STL
pentagon_prism.val().exportStl("Const.stl")