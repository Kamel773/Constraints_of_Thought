from cadquery import cq

# Define the points of the star shape
points = [(0, 0.07722659), (0.01489577, 0.03904715), (0.07129721, 0.03904715), (0.01778815, 0.01070181), (0.05105054, -0.0378901), (0, -0.0083879), (-0.0539429, -0.03470857), (-0.02183747, 0.006074), (-0.07071871, 0.02429601), (-0.01865585, 0.036444), (0.0, 0.0772265)]

# Create a sketch of the star shape
star_sketch = cq.Sketch()
for i in range(len(points)):
    if i == 0:
        star_sketch = star_sketch.vertex(*points[i])
    else:
        star_sketch = star_sketch.lineTo(*points[i])
star_sketch = star_sketch.close()

# Create a 3D object from the sketch and extrude it
star_obj = star_sketch.extrude(0.0634998086654784)

# Scale the 3D object
scaled_star_obj = star_obj.scale(9.711714302145034)

# Export the 3D object as an STL file
scaled_star_obj.val().exportStl("ToT.stl")