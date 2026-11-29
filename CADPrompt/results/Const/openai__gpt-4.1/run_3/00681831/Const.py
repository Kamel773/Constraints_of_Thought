import cadquery as cq

# Parameters
cylinder_diameter = 0.955953
cylinder_width = 0.295686
trapezium_base = 0.163062
trapezium_top = 0.163062
trapezium_height = cylinder_diameter - 0.698688  # 0.257265
translate_vec = (0, cylinder_width/2, -0.272116)

# Step 1: Draw and extrude the circle for the base of the cylinder
circle = cq.Workplane("XY").circle(cylinder_diameter/2).extrude(cylinder_width)

# Step 2: Define the trapezium to subtract
# Place the trapezium so its top side aligns with the top of the circle
# The circle is centered at (0,0), so top is at y = +radius
circle_radius = cylinder_diameter / 2
trapezium_top_y = circle_radius  # y coordinate of the top edge of the circle
trapezium_bottom_y = trapezium_top_y - trapezium_height

# Trapezium points (isosceles, top and base equal)
# Center the trapezium horizontally on the circle
p1 = (-trapezium_top/2, trapezium_top_y)      # Top left
p2 = ( trapezium_top/2, trapezium_top_y)      # Top right
p3 = ( trapezium_base/2, trapezium_bottom_y)  # Bottom right
p4 = (-trapezium_base/2, trapezium_bottom_y)  # Bottom left
trapezium_pts = [p1, p2, p3, p4]

# Step 3: Make the trapezium as a closed polyline, then extrude as a solid
trapezium = cq.Workplane("XY").polyline(trapezium_pts).close().extrude(cylinder_width)

# Step 4: Subtract trapezium solid from the cylinder solid
profile = circle.cut(trapezium)

# Step 5: Translate the solid
final_obj = profile.translate(translate_vec)

# Export as STL
final_obj.val().exportStl("Const.stl")