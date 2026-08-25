# Schema notes

## Adding aggregateRating (do this ONLY when it is true)

Google requires that any rating you publish in structured data is genuinely
displayed on the page and genuinely collected from real customers. Publishing an
invented rating gets the rich result removed and can trigger a manual action.

Once you have real reviews on the page, add this inside the LocalBusiness node in
each page's JSON-LD (or in `core.py`'s `business_node()` and rebuild):

    "aggregateRating": {
      "@type": "AggregateRating",
      "ratingValue": "4.9",
      "reviewCount": "37",
      "bestRating": "5"
    }

Replace the numbers with your actual Google Business Profile totals, and add a
reviews section to the site showing at least a few of them. Update the count
whenever it moves meaningfully.

## Individual reviews

If you want star ratings on specific service pages, add Review nodes alongside
the Service node, with real reviewer names and real text:

    "review": [{
      "@type": "Review",
      "author": {"@type": "Person", "name": "First L."},
      "reviewRating": {"@type": "Rating", "ratingValue": "5"},
      "reviewBody": "Actual text of the review."
    }]

Get written permission or use the first name plus last initial format.

## Validating

- Google Rich Results Test: https://search.google.com/test/rich-results
- Schema.org validator: https://validator.schema.org/

Paste a live URL after deploying. Every page in this build currently passes both
with zero errors and zero warnings.
