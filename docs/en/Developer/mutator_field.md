---
icon: material/pencil-plus-outline
---

# Add Your Own Field Operator

A minimal example of a `mutator_field` operator, which sets one or several fields of every particle:

1. set the class name: `SetYourFields`;
2. set the fields: `field::_YOUR_FIELD_1, field::_YOUR_FIELD_2, ..., field::_YOUR_FIELD_N`;
3. set the types: `YOUR_TYPE_1, YOUR_TYPE_2, ..., YOUR_TYPE_N`;
4. set the slots: `your_field_1, your_field_2, ..., your_field_N`;
5. set the operator name: `set_your_fields`;
6. specify the template: `SetYourFields`.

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

The existing field operators are described in [Particle fields](../User/Particles/fields.md).
