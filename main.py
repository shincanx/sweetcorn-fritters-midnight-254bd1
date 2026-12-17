import os

TEXT = """Crisp Sweetcorn Fritters, Hot-Sauce Dip
Makes 6 fritters. One bowl, one pan, 12 minutes, no chopping.
Need: 200g drained tinned sweetcorn; 50g plain flour; 1 egg; 2 tbsp milk; 20g grated hard cheese; 1/2 tsp baking powder; 1/2 tsp smoked paprika; 1/4 tsp garlic powder; 1/4 tsp salt; 2 tbsp oil.
Dip: 2 tbsp yogurt or mayonnaise plus 1/2 tsp hot sauce.
1. Whisk flour, baking powder, paprika, garlic powder and salt in a bowl.
2. Beat in egg and milk to a thick batter that drops slowly off a spoon.
3. Fold in sweetcorn and cheese. Rest 2 minutes; heat a pan on medium.
4. Add oil. Drop in 6 heaped tablespoons of batter; flatten slightly.
5. Fry 2-3 minutes per side until deep golden, edges crisp and lacy. Drain on paper.
6. Stir the dip; eat hot, dunking as you go.
Pro tip: pat the corn dry first - wet corn steams from inside, giving pale, floppy fritters instead of a crisp shell."""

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
print(len(TEXT))
