from pydantic import BaseModel, Field, computed_field
from typing import Literal, Annotated

# pydantic model to validate incoming data
class UserInput(BaseModel):
    age: Annotated[int, Field(..., gt=0, lt=120, description='Age of the user')]
    weight: Annotated[float, Field(..., gt=0, description='Weight of the user')]
    height: Annotated[float, Field(..., gt=0, lt=2.5, description='Height of the user')]
    gender: Annotated[Literal['male', 'female'], Field(..., description="gender of the user")]
    smoker: Annotated[bool, Field(..., description='Is user a smoker')]
    children: Annotated[int, Field(..., description="No. of children's user have")]
    region: Annotated[Literal['southwest', 'southeast', 'northwest', 'northeast'], Field(..., description='region in which user is residing')]

    @computed_field
    @property
    def bmi(self) -> float:
        return self.weight / (self.height ** 2)

    @computed_field
    @property
    def sex(self) -> int:
        return 1 if self.gender == 'male' else 0

    @computed_field
    @property
    def smoker_code(self) -> int:
        return 1 if self.smoker else 0

    @computed_field
    @property
    def region_code(self) -> int:
        if self.region == 'southwest':
            return 3
        elif self.region == 'southeast':
            return 2
        elif self.region == 'northwest':
            return 1
        else:
            return 0