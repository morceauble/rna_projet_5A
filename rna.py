# get rna structures with 3d coordinates of atoms
# https://www.rcsb.org/
# https://search.rcsb.org/index.html
# http://rnapdbee.cs.put.poznan.pl/

# install jq and x3dna-dssr
# https://jqlang.github.io/jq/
# http://web.x3dna.org/
import requests, os, subprocess, sys

DIR = 'pdb-files'
os.makedirs(DIR, exist_ok = True)
DSSR = 'dssr/x3dna-dssr' # you should install it by yourself

def download():
  urla = 'https://search.rcsb.org/rcsbsearch/v2/query?json='
  q = """
  {
    "query": {
      "type": "terminal",
      "service": "text",
      "parameters": {
       "attribute": "struct_keywords.pdbx_keywords",
       "operator": "contains_phrase",
       "value": "RNA"
      }
    },
    "request_options": {
      "paginate": {
        "start": 0,
        "rows": 10000
      }
    },
    "return_type": "entry"
  }
  """
  # Note that the maximum number of hits that can be retrieved in a single pagination request, with start and rows, is 10,000.
  # we have like 5951 entries, so it is ok, at least for now
  response = requests.get(urla + q)
  r = response.json()
  PDBids = [element['identifier'] for element in r['result_set']]
  # now PDBids contains PDF identifiers for RNA structures
  for ID in PDBids:
    # get data
    # produce extended dot-bracket notation
    print ('Download ' + ID)
    r = requests.get('https://files.rcsb.org/download/' + ID + '.cif.gz', allow_redirects = True)
    f = open(DIR + '/' + ID + '.cif.gz', 'wb')
    # only relatively small structures are stored in pdb format, bigger should be in PDB/mmCIF
    # if you want download them, you should change .pdb to .cif
    f.write(r.content)
    f.close()

def gunzip():
   subprocess.run('gunzip '+ DIR +'/*.gz', shell = True)
   # some 106 files will not gunzip because they contain an error instead of gzip archive
   # One example is 8T8B.pdb.gz
   # actually we should maybe download then in mmCIF format not pdb.
   
def produce_edbn():
  for filename in os.listdir(DIR):
      path = os.path.join(DIR, filename)
      # checking if it is a file
      if os.path.isfile(path):
        # seems that small strucutres are contaiend in pdb format and largest (like 8T8B) in cif.
        # we process only cif here
        if path.endswith('cif'):
          ID = filename.split('.')[0].upper()
          #print ('Process ' + ID, file=sys.stderr)
          # get all chains as a whole and separated
          try:
            edbns = subprocess.check_output(DSSR + ' -i=' + path + """ -json 2>/dev/null | jq -r '.dbn | keys_unsorted[] as $k | "\($k) \(.[$k] | .sstr)"'""",
                                           shell = True)
            for edbn in edbns.decode('utf-8').splitlines():
              #print (ID, edbn)
              # Write this line in a text file .txt
              with open('output.txt', 'a') as output_file:
                output_file.write(ID + ' ' + edbn + '\n')
                
          except Exception as inst:
            a=1
            #warning = subprocess.check_output(DSSR + ' -i=' + path + """ -json 2>/dev/null | jq -r '.warning'""",
                                           #shell = True).decode('utf-8').strip()
            #print (ID, 'WARNING', warning)
          # & means another chain... in edbn
          # should we take chain by chain??? split them by & then.

download()
gunzip()
produce_edbn()

# examples:

# 3Q50 is small and interesing... 1DDY also??? 2K4C???
# CUGGGUCGCAGUAACCCCAGUUAACAAAACAAG
# (((((...[.[....))))).........]..] http://rnapdbee.cs.put.poznan.pl/
# ((((([.{<<{....))))).......].}}>>  bpRNA_PDB_518??? why???
# CUGGGUCGCAGUAACCCCAGUUAACAAAACAAG&g
# (((((...[.[...{))))).........]..]&} DSSR v2.4.2-2023may01
#                                     it seems that the last g is PRF another molecule bounded to this...

# http://rnapdbee.cs.put.poznan.pl/

# compare 6C8L and 5D5L chains...
# ./dssr/x3dna-dssr -i=pdb-files/5D5L.pdb --json 2>/dev/null | jq .dbn
# ./dssr/x3dna-dssr -i=pdb-files/6C8L.pdb --json 2>/dev/null | jq .dbn

# QUESTION: what are the strains exactly dependend or independent stuff?

# TODO: what to do with structures presented only in mmCIF format, like 8T8B ?
#       what to do with several chains presented in one PDB file ? 5E3H ?


