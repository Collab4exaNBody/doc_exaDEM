---
icon: material/pencil-plus-outline
---

# Ajouter son propre opérateur de champ

Voici un exemple minimal d'opérateur `mutator_field`, qui affecte une valeur à un ou plusieurs champs de toutes les
particules :

1. choisir le nom de la classe : `SetYourFields` ;
2. choisir les champs : `field::_YOUR_FIELD_1, field::_YOUR_FIELD_2, ..., field::_YOUR_FIELD_N` ;
3. choisir les types : `YOUR_TYPE_1, YOUR_TYPE_2, ..., YOUR_TYPE_N` ;
4. choisir les slots : `your_field_1, your_field_2, ..., your_field_N` ;
5. choisir le nom de l'opérateur : `set_your_fields` ;
6. préciser le template : `SetYourFields`.

```cpp linenums="1"
#include <exaDEM/set_fields.hpp>
namespace exaDEM
{
  using namespace exanb;
  template<typename GridT
    , class = AssertGridHasFields< GridT, field::_YOUR_FIELD_1, field::_YOUR_FIELD_2, ..., field::_YOUR_FIELD_N>
    >
  class SetYourFields : public OperatorNode
  {
    static constexpr YOUR_TYPE_1 default_field_value_1 = YOUR_TYPE_1();
    static constexpr YOUR_TYPE_2 default_field_value_2 = YOUR_TYPE_2();
    ...
    static constexpr YOUR_TYPE_N default_field_value_N = YOUR_TYPE_N();
    using ComputeFields = FieldSet< field::_YOUR_FIELD_1, field::_YOUR_FIELD_2, ..., field::_YOUR_FIELD_N>;
    static constexpr ComputeFields compute_field_set {};

    ADD_SLOT( GridT, grid , INPUT_OUTPUT );
    ADD_SLOT( YOUR_TYPE_1, your_field_1, INPUT, default_field_value_1, DocString{"default value for all particles"} );
    ADD_SLOT( YOUR_TYPE_2, your_field_2, INPUT, default_field_value_2, DocString{"default value for all particles"} );
    ...
    ADD_SLOT( YOUR_TYPE_N, your_field_N, INPUT, default_field_value_N, DocString{"default value for all particles"} );

    public:

    inline std::string documentation() const override final
    {
      return R"EOF(
                This operator sets the ... value(s) for every particles.
              )EOF";
    }

    inline void execute () override final
    {
      SetFunctor<YOUR_TYPE_1, YOUR_TYPE_2, ..., YOUR_TYPE_N> func = {
        {*your_field_1},
        {*your_field_2},
        ...,
        {*your_field_N}
      };
      compute_cell_particles(
        *grid, false, func,
        compute_field_set,
        parallel_execution_context("set_your_fields")
      );
    }
  };
  template<class GridT> using SetYourFieldsTmpl = SetYourFields<GridT>;

  // === register factories ===
  ONIKA_AUTORUN_INIT(set_your_fields)
  {
    OperatorNodeFactory::instance()->register_factory( "set_your_fields", make_grid_variant_operator< SetYourFieldsTmpl > );
  }
}
```

Les opérateurs de champs existants sont décrits dans [Champs des particules](../User/Particles/fields.md).
