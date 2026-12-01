"""
OpenArticulate-AI
Experimental Blender articulation and animation toolkit.
License: MIT

Run inside Blender's Python environment.
"""

import bpy
import math


def create_articulated_model(segments=8, spacing=1.4):
    """Create a segmented model with animated joints."""
    if segments < 2 or spacing <= 0:
        raise ValueError("Invalid segment count or spacing")

    collection = bpy.data.collections.new("OpenArticulate")
    bpy.context.scene.collection.children.link(collection)

    previous_joint = None

    for i in range(segments):
        joint = bpy.data.objects.new(f"Joint_{i:02d}", None)
        collection.objects.link(joint)

        if previous_joint is not None:
            joint.parent = previous_joint
            joint.location.x = spacing

        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.6)
        segment = bpy.context.object
        segment.name = f"Segment_{i:02d}"

        for old_collection in list(segment.users_collection):
            old_collection.objects.unlink(segment)

        collection.objects.link(segment)
        segment.parent = joint
        segment.location = (0, 0, 0)
        segment.scale = (1.0, 0.8, 0.7)

        for polygon in segment.data.polygons:
            polygon.use_smooth = True

        if i > 0:
            for frame in range(1, 121, 5):
                angle = math.sin(frame * 0.08 - i * 0.5)
                joint.rotation_euler.z = angle * 0.25
                joint.keyframe_insert(
                    data_path="rotation_euler",
                    frame=frame
                )

        previous_joint = joint

    bpy.context.scene.frame_start = 1
    bpy.context.scene.frame_end = 120
    bpy.context.scene.frame_set(1)

    return collection


if __name__ == "__main__":
    create_articulated_model()
    print("OpenArticulate prototype created successfully.")
