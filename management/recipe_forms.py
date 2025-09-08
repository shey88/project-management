from django import forms
from django.forms import inlineformset_factory
from .models import Recipe, Ingredient, Instruction, Comment, Rating


class RecipeForm(forms.ModelForm):
    class Meta:
        model = Recipe
        fields = ['title', 'category', 'description', 'image', 'prep_time', 
                  'cook_time', 'servings', 'difficulty']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }
    
    def clean_title(self):
        title = self.cleaned_data.get('title')
        if Recipe.objects.filter(title__iexact=title).exists():
            if not self.instance.pk or self.instance.title != title:
                raise forms.ValidationError("A recipe with this title already exists.")
        return title


class IngredientForm(forms.ModelForm):
    class Meta:
        model = Ingredient
        fields = ['name', 'quantity']


class InstructionForm(forms.ModelForm):
    class Meta:
        model = Instruction
        fields = ['step_number', 'description']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 2}),
        }


# Create formsets for ingredients and instructions
IngredientFormSet = inlineformset_factory(
    Recipe, Ingredient, form=IngredientForm,
    extra=3, can_delete=True
)

InstructionFormSet = inlineformset_factory(
    Recipe, Instruction, form=InstructionForm,
    extra=3, can_delete=True
)


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['text']
        widgets = {
            'text': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Share your thoughts on this recipe...'}),
        }


class RatingForm(forms.ModelForm):
    class Meta:
        model = Rating
        fields = ['value']
        widgets = {
            'value': forms.RadioSelect()
        }


class RecipeSearchForm(forms.Form):
    query = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={'placeholder': 'Search recipes...'})
    )
    category = forms.ModelChoiceField(
        queryset=None,
        required=False,
        empty_label="All Categories"
    )
    difficulty = forms.ChoiceField(
        choices=[('', 'Any Difficulty')] + Recipe.DIFFICULTY_CHOICES,
        required=False
    )
    max_time = forms.IntegerField(
        required=False,
        widget=forms.NumberInput(attrs={'placeholder': 'Max total time (minutes)'})
    )
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        from .models import Category
        self.fields['category'].queryset = Category.objects.all()