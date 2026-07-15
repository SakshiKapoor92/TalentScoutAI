from backend.cache.parser_cache import ParserCache


ParserCache.save(

    "Need Java Developer",

    {

        "job_title": "Java Developer"

    }

)

print(ParserCache.get("Need Java Developer"))

print(ParserCache.size())