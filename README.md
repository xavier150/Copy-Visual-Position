# Copy Visual Position
The addon **Copy Visual Position** allows you to easily copy/paste the visual position of several elements in the scene, such as Objects, Bones, or Vertices, to another element in Edit Mode.

![image](https://github.com/user-attachments/assets/344d17d1-20a9-4c60-9642-de8b20fd1361)


Video: [https://youtu.be/ErvI4cq4k1c](https://youtu.be/ErvI4cq4k1c)  (OLD)

# How It Works
In Blender, go to **View3D > Tool > Copy Visual Position**.  
There are two panels:

- **One by One**: This allows you to copy and paste the visual location, rotation, and scale of a single object. You can also modify the values before applying them.

- **Packed**: This allows you to copy and paste the visual transforms of several objects.  
  This can be very useful in animation for IK/FK switching or to move a parent object without moving the children.  
  *(Due to the hierarchy of certain objects, it may sometimes be necessary to click the paste button multiple times.)*
  Enable **Use Clipboard** in both files to transfer packed positions between Blender files or instances.
  Objects and bones are matched by name; vertices are matched by index. The clipboard stores one
  copied type at a time, and copying other content replaces it. With the option disabled, positions
  remain stored in the scene as before.


# Documentation
- [Home](https://github.com/xavier150/Copy-Visual-Position/wiki)
- [Release-Logs](https://github.com/xavier150/Copy-Visual-Position/wiki/Release‐Logs)
