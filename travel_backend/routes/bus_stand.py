from fastapi import APIRouter,Depends,HTTPException
from typing import List
from travel_backend.schemas.bus_stand import BusStandCreate,BusStandResponse
from travel_backend.database import bus_stands_collection

router = APIRouter(
    prefix="/bus_stands",
    tags=["Bus Stands"]
)

@router.post("/", response_model=BusStandResponse)
def create_bus_stand(bus_stand: BusStandCreate):
    bus_stand_dict = bus_stand.model_dump()
    insert_result = bus_stands_collection.insert_one(bus_stand_dict)
    return BusStandResponse(
        id=str(insert_result.inserted_id),
        **bus_stand_dict
    )


@router.get("/", response_model=List[BusStandResponse])
def get_bus_stands():
    bus_stands = []
    results = bus_stands_collection.find()

    for bus_stand in results:
        # remove "_id" using dictionary comprehension
        cleaned_data = {key: value for key, value in bus_stand.items() if key != "_id"}

        bus_stands.append(
            BusStandResponse(
                id=str(bus_stand["_id"]),
                **cleaned_data
            )
        )

    return bus_stands
