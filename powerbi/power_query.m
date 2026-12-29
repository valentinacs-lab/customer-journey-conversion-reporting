let
    Source = Csv.Document(File.Contents("C:\ruta\data\leads.csv"), [Delimiter=",", Encoding=65001]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Promoted, {{"created_at", type datetime}, {"first_response_min", type number}, {"after_hours", Int64.Type}, {"contacted", Int64.Type},
        {"appointment_booked", Int64.Type}, {"attended", Int64.Type}, {"won", Int64.Type}, {"revenue", type number}})
in
    Typed
