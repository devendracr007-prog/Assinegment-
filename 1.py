"""
Algorithm: Arrange Clothes in Almirah

1. Categorize the clothes:
   - Separate all clothes into 3 piles based on how often they are used:
     > Daily use (t-shirts, lower, gym wear)
     > Occasional use (office wear, party clothes)
     > Rare use (winter jackets, heavy traditional wear)

2. Assign shelves based on reach:
   - Middle Shelves (Easiest to reach):
     Place the 'Daily use' pile here. This reduces the time needed to find
     everyday items.
   
   - Top and Bottom Shelves:
     Place the 'Occasional use' clothes on the shelf just above the middle.
     Place the 'Rare use' clothes on the very top or very bottom shelf since 
     they aren't needed often.

3. Packing style inside the shelf:
   - For daily t-shirts and jeans: Fold them and stack them vertically (like books)
     instead of one on top of another. This saves space and lets me see everything 
     at once without digging.
   - For formal shirts: Hang them if there is a rod to avoid ironing again.
   - For small items (socks, handkerchiefs): Put them in a small box or corner
     so they don't get lost among big clothes.
"""