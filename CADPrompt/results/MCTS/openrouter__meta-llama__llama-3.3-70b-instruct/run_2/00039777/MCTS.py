from cadquery import cq

# Step 1: Sketch the pentagon-like shape
pentagon = cq.Workplane("XY").polyline(
    [(0, 0), (0.725228, 0), (0.932436, 0.725228/4 + 0.0155), 
     (1.05676, 0.725228/2), (0.932436, 0.725228 - (0.725228/4 + 0.0155)), 
     (0.725228, 0.725228), (0, 0.725228)]
).close()

# Step 2: Extrude the sketched pentagon-like shape
def create_pentagon():
    pentagon = cq.Workplane("XY").polyline(
        [(0, 0), (0.725228, 0), (0.932436, 0.725228/4 + 0.0155), 
         (1.05676, 0.725228/2), (0.932436, 0.725228 - (0.725228/4 + 0.0155)), 
         (0.725228, 0.725228), (0, 0.725228)]
    ).close()
    pentagon = pentagon.extrude(0.103604)
    return pentagon

# Step 3: Translate and rotate the extruded pentagon-like object
result = create_pentagon().translate((0, 0, 0)).rotate((0, 0, 0), (0, 0, 1), 0)

# Step 4: Refine the top two edges of the pentagon-like object
# Since CadQuery does not directly support creating edges at an obtuse angle very close to 180 degrees,
# we will use the existing vertices to create the pentagon-like shape.
result = result.val().exportStl("MCTS.stl")