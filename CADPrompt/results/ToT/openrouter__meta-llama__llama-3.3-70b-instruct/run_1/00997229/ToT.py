from cadquery import cq

# Create a new CadQuery assembly
# assembly = cq.Assembly()  # This line has been commented out as it's not being used

# Create a sketch of a long rectangle
rect = cq.Workplane("XY").rect(0.848067, 0.197368)

# Replace the ends of the rectangle with two circles
sketch = (cq.Workplane("XY")
           .moveTo(0.848067/2, 0.197368/2)
           .circle(0.157782/2).moveTo(-0.848067/2, 0.197368/2)
           .circle(0.196626/2))

# Extrude the sketch to form the basic shape of the wrench
wrench = sketch.extrude(0.1)

# Create two circular holes within the two circular ends of the wrench
hole1 = (cq.Workplane("XY")
          .moveTo(0, 0)
          .circle(0.094737/2).extrude(-0.1))
hole2 = (cq.Workplane("XY")
          .moveTo(-0.848067, 0)
          .circle(0.094737/2).extrude(-0.1))

# Subtract the holes from the wrench
result = wrench.cut(hole1).cut(hole2)

# Export the result as an STL file
result.val().exportStl("ToT.stl")