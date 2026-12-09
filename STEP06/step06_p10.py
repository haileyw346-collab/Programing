# Hailey Wilson
# 12/9/26
# Keep adding until done

packed = []

item = input("Item (done to stop): ")

while item.lower() != "done":
    packed.append(item)
    item = input("Item (done to stop): ")

print(f"You packed {len(packed)} items:")
for i in packed:
    print(f"- {i}")