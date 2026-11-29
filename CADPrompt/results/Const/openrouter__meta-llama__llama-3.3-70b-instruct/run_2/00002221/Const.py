from cadquery import Workplane, Assembly, Color

# Step 1: Create the first extruded rectangle
rectangle1 = (Workplane("XY")
              .rect(0.0625, 0.75)
              .extrude(0.0034))

# Step 2: Create the second extruded rectangle
rectangle2 = (Workplane("XY")
              .rect(0.0625, 0.75)
              .extrude(0.0034))

# Step 3 & 4: Position the second rectangle perpendicular to the first rectangle
# and align the edges to form a right angle
rectangle2 = rectangle2.rotate((0,0,1), (0,0,0), 90)
rectangle2 = rectangle2.translate((0.0625, 0, 0))

# Step 5: Combine the two rectangles using a Boolean union operation
result = rectangle1.union(rectangle2)

# Export the result as an STL file
result.val().exportStl("Const.stl")