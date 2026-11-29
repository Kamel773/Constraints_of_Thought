# Import the cadquery library
import cadquery as cq

# Create a workplane and draw a rectangle
result = cq.Workplane('XY').rect(1.5, 0.017559).extrude(0.546823)

# Select the top face and create holes
result = result.faces('<Z').hole(0.301003, 0.446488, 0.050167).hole(0.301003, 0.446488 + 0.301003 + 0.050167, 0.050167).hole(0.301003, 0.446488 + 2 * (0.301003 + 0.050167), 0.050167)

# Rotate the result about the z-axis
result = result.rotateAbout((0,0,1), 180)

# Export the result as an STL file
result.val().exportStl('CTP.stl')